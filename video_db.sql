/*
 Navicat Premium Data Transfer

 Source Server         : sjk
 Source Server Type    : MySQL
 Source Server Version : 80043
 Source Host           : localhost:3306
 Source Schema         : video_db

 Target Server Type    : MySQL
 Target Server Version : 80043
 File Encoding         : 65001

 Date: 19/12/2025 17:30:03
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for announcements
-- ----------------------------
DROP TABLE IF EXISTS `announcements`;
CREATE TABLE `announcements`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `publisher_id` int NOT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_announcements_id`(`id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of announcements
-- ----------------------------
INSERT INTO `announcements` VALUES (1, '第一条公告', '自制弹幕视频网站欢迎您的到来！', 1, '2025-12-19 04:52:38');

-- ----------------------------
-- Table structure for comments
-- ----------------------------
DROP TABLE IF EXISTS `comments`;
CREATE TABLE `comments`  (
  `comment_id` int NOT NULL AUTO_INCREMENT,
  `video_id` int NOT NULL,
  `user_id` int NOT NULL,
  `content` varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `like_count` int NULL DEFAULT NULL,
  `parent_id` int NULL DEFAULT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  `updated_time` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`comment_id`) USING BTREE,
  INDEX `ix_comments_comment_id`(`comment_id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 23 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of comments
-- ----------------------------
INSERT INTO `comments` VALUES (23, 9, 1, '欢迎大家的观看', 1, NULL, '2025-12-19 07:21:34', '2025-12-19 07:22:02');
INSERT INTO `comments` VALUES (24, 9, 6, '主播主播加油', 0, 23, '2025-12-19 07:22:01', '2025-12-19 07:22:01');

-- ----------------------------
-- Table structure for danmus
-- ----------------------------
DROP TABLE IF EXISTS `danmus`;
CREATE TABLE `danmus`  (
  `danmu_id` int NOT NULL AUTO_INCREMENT,
  `video_id` int NOT NULL,
  `user_id` int NOT NULL,
  `content` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `color` varchar(7) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `position` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `time` float NOT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`danmu_id`) USING BTREE,
  INDEX `ix_danmus_danmu_id`(`danmu_id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 10 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of danmus
-- ----------------------------
INSERT INTO `danmus` VALUES (8, 9, 1, '开始播放', '#ffffff', 'scroll', 0, '2025-12-19 07:12:34');
INSERT INTO `danmus` VALUES (9, 9, 1, '666', '#ffffff', 'scroll', 3.65984, '2025-12-19 07:12:43');

-- ----------------------------
-- Table structure for favorites
-- ----------------------------
DROP TABLE IF EXISTS `favorites`;
CREATE TABLE `favorites`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `video_id` int NOT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_favorites_id`(`id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of favorites
-- ----------------------------
INSERT INTO `favorites` VALUES (5, 6, 9, '2025-12-19 07:21:06');

-- ----------------------------
-- Table structure for notifications
-- ----------------------------
DROP TABLE IF EXISTS `notifications`;
CREATE TABLE `notifications`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `type` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `source_id` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `is_read` int NULL DEFAULT 0,
  `created_time` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of notifications
-- ----------------------------
INSERT INTO `notifications` VALUES (9, 1, 'like_video', '有人点赞了你的视频: ybc', '9', 0, '2025-12-19 07:21:05');
INSERT INTO `notifications` VALUES (10, 1, 'like_video', '有人点赞了你的视频: ybc', '9', 0, '2025-12-19 07:21:47');
INSERT INTO `notifications` VALUES (11, 1, 'reply', '有人回复了你的评论: 主播主播加油...', '9', 0, '2025-12-19 07:22:01');
INSERT INTO `notifications` VALUES (12, 1, 'like_comment', '有人点赞了你的评论: 欢迎大家的观看...', '9', 0, '2025-12-19 07:22:02');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `login_token` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `token_expire` datetime NULL DEFAULT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  `updated_time` datetime NULL DEFAULT NULL,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'user',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'active',
  `bio` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `avatar_url` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `email` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`user_id`) USING BTREE,
  UNIQUE INDEX `ix_users_username`(`username` ASC) USING BTREE,
  UNIQUE INDEX `login_token`(`login_token` ASC) USING BTREE,
  INDEX `ix_users_user_id`(`user_id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, 'ybc', '$2b$12$NaD2LWMt8xPTX4288euOOuRzB4SDXHXcy1A4HDkb8veZ5038fk9La', '44bdb6ab-197f-4882-95b9-46fd531cb3b0', '2025-12-26 08:14:20', '2025-12-12 09:25:39', '2025-12-19 08:14:20', 'user', 'active', '一个写代码的小卡拉米', 'https://p0.ssl.qhimgs1.com/sdr/400__/t017ba9b0a98d9c0724.jpg', NULL);
INSERT INTO `users` VALUES (6, 'baiyi', '$2b$12$V8pGhPfqACQp53ML8mXE5eSMREHA429b8uJ7XXTES3du6/eYHai1K', NULL, NULL, '2025-12-19 06:23:47', '2025-12-19 08:14:15', 'user', 'active', NULL, NULL, NULL);

-- ----------------------------
-- Table structure for videos
-- ----------------------------
DROP TABLE IF EXISTS `videos`;
CREATE TABLE `videos`  (
  `video_id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `description` varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `cover_url` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `video_url` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `duration` float NULL DEFAULT NULL,
  `view_count` int NULL DEFAULT NULL,
  `like_count` int NULL DEFAULT NULL,
  `category` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `created_time` datetime NULL DEFAULT NULL,
  `uploader_id` int NULL DEFAULT NULL,
  PRIMARY KEY (`video_id`) USING BTREE,
  INDEX `ix_videos_video_id`(`video_id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 10 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of videos
-- ----------------------------
INSERT INTO `videos` VALUES (9, 'ybc', 'ybc', 'https://p0.ssl.qhimgs1.com/t04a91a765b2c6512de.jpg', '/static/7abf8e0d-e996-4a15-acb2-c77fea724bb9.mp4', 83, 12, 3, '鬼畜', '2025-12-19 07:12:21', 1);
INSERT INTO `videos` VALUES (10, 'baiyi', 'baiyi', 'https://p5.ssl.qhimgs1.com/sdr/400__/t0436c253f05d925525.jpg', '/static/e6fa9bec-0ad2-4e50-9c10-fd7df4c3205c.mp4', 90, 1, 0, '鬼畜', '2025-12-19 07:50:16', 6);

SET FOREIGN_KEY_CHECKS = 1;
